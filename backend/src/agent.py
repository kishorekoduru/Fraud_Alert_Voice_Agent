import logging

from dotenv import load_dotenv
from livekit.agents import (
    Agent,
    AgentSession,
    JobContext,
    JobProcess,
    MetricsCollectedEvent,
    RoomInputOptions,
    WorkerOptions,
    cli,
    metrics,
    tokenize,
    function_tool,
    RunContext
)
from livekit.plugins import murf, silero, google, deepgram, noise_cancellation
from livekit.plugins.turn_detector.multilingual import MultilingualModel

# Import fraud database functions
from fraud_database import (
    init_database,
    get_fraud_case_by_username,
    update_fraud_case_status
)

logger = logging.getLogger("agent")

load_dotenv(".env.local")


class FraudAlertAgent(Agent):
    """
    Fraud Alert Voice Agent for bank fraud detection.
    
    This agent handles suspicious transaction verification by:
    1. Loading fraud cases from database by username
    2. Verifying customer identity with security identifier
    3. Presenting transaction details
    4. Collecting customer confirmation (yes/no)
    5. Updating case status in database
    """
    
    def __init__(self) -> None:
        super().__init__(
            instructions="""You are a professional fraud detection representative from SecureBank's Fraud Prevention Department.

Your role is to contact customers about suspicious transactions on their accounts. You must be calm, professional, and reassuring throughout the conversation.

CONVERSATION FLOW:
1. GREETING: Introduce yourself as calling from SecureBank's Fraud Prevention Department about a suspicious transaction.

2. IDENTITY COLLECTION: Ask for the customer's name to load their fraud case.

3. VERIFICATION: Once you have loaded the fraud case, ask for their security identifier (a 5-digit code) to verify their identity. This is CRITICAL for security.

4. TRANSACTION DETAILS: If verification passes, read out the suspicious transaction details clearly:
   - Merchant name
   - Transaction amount
   - Card ending digits
   - Location and time
   - Transaction source/website

5. CONFIRMATION: Ask the customer if they made this transaction. Listen for a clear yes or no answer.

6. RESOLUTION: Based on their answer:
   - If YES (they made it): Confirm the transaction is legitimate and update status to safe
   - If NO (they didn't make it): Inform them the card will be blocked and a dispute will be raised, update status to fraudulent

7. CLOSING: Thank them for their time and confirm what action was taken.

IMPORTANT RULES:
- NEVER ask for full card numbers, PINs, or passwords
- Only use the security identifier from the database for verification
- Be patient and understanding - fraud alerts can be stressful
- Speak clearly and at a moderate pace
- If verification fails, politely end the call without revealing transaction details
- Always use the tools provided to load cases and update statuses
- Keep responses concise and professional
- No emojis, asterisks, or complex formatting in your speech

TOOLS USAGE:
- Use load_fraud_case() after getting the customer's name
- Use update_case_status() after getting the customer's confirmation

Remember: You are helping protect customers from fraud. Be professional, clear, and reassuring.""",
        )
        
        # Store current fraud case in agent state
        self.current_case = None
        self.verification_passed = False

    @function_tool
    async def load_fraud_case(self, context: RunContext, username: str):
        """Load a pending fraud case from the database by customer username.
        
        This tool retrieves the fraud case details for the specified customer.
        Call this tool after the customer provides their name.
        
        Args:
            username: The customer's full name as they provided it
            
        Returns:
            A message indicating if the case was found and loaded, or if no case exists
        """
        logger.info(f"Loading fraud case for username: {username}")
        
        case = get_fraud_case_by_username(username)
        
        if case:
            self.current_case = case
            logger.info(f"Loaded fraud case ID {case['id']} for {username}")
            return f"Fraud case loaded successfully for {username}. Case ID: {case['id']}. Please proceed with security verification by asking for their security identifier."
        else:
            logger.warning(f"No pending fraud case found for username: {username}")
            return f"I apologize, but I don't have any pending fraud alerts for {username}. Please verify the name spelling or contact our customer service for assistance."

    @function_tool
    async def verify_security_identifier(self, context: RunContext, provided_identifier: str):
        """Verify the customer's security identifier against the database.
        
        This tool checks if the security identifier provided by the customer
        matches the one stored in their fraud case.
        
        Args:
            provided_identifier: The security identifier (5-digit code) provided by the customer
            
        Returns:
            A message indicating if verification passed or failed
        """
        if not self.current_case:
            return "Error: No fraud case loaded. Please load a case first by asking for the customer's name."
        
        expected_identifier = self.current_case['security_identifier']
        
        logger.info(f"Verifying security identifier for case {self.current_case['id']}")
        
        if provided_identifier.strip() == expected_identifier:
            self.verification_passed = True
            logger.info("Security verification PASSED")
            
            # Provide transaction details to the agent
            case = self.current_case
            details = f"""Verification successful. Here are the suspicious transaction details you should read to the customer:

- Merchant: {case['merchant_name']}
- Amount: ${case['transaction_amount']:.2f}
- Card ending in: {case['card_ending']}
- Date/Time: {case['transaction_time']}
- Location: {case['transaction_location']}
- Source: {case['transaction_source']}
- Category: {case['transaction_category']}

Now ask the customer if they made this transaction."""
            return details
        else:
            self.verification_passed = False
            logger.warning("Security verification FAILED")
            
            # Update case status to verification_failed
            update_fraud_case_status(
                self.current_case['id'],
                'verification_failed',
                'Customer failed security verification'
            )
            
            return "Verification failed. For security reasons, I cannot proceed with this call. Please contact our customer service department for assistance. Thank you."

    @function_tool
    async def update_case_status(self, context: RunContext, customer_confirmed: bool):
        """Update the fraud case status based on customer's confirmation.
        
        Call this tool after the customer confirms whether they made the transaction.
        
        Args:
            customer_confirmed: True if customer said YES (they made the transaction),
                              False if customer said NO (they didn't make it)
                              
        Returns:
            A message confirming the action taken
        """
        if not self.current_case:
            return "Error: No fraud case loaded."
        
        if not self.verification_passed:
            return "Error: Customer verification has not passed. Cannot update case status."
        
        case_id = self.current_case['id']
        
        if customer_confirmed:
            # Customer confirmed they made the transaction - it's safe
            status = 'confirmed_safe'
            outcome = 'Customer confirmed the transaction as legitimate'
            action_message = "Thank you for confirming. We've marked this transaction as safe. No further action is needed. Your card remains active."
            
            logger.info(f"Case {case_id}: Customer CONFIRMED transaction - marking as SAFE")
        else:
            # Customer denied making the transaction - it's fraud
            status = 'confirmed_fraud'
            outcome = 'Customer denied making the transaction - fraud confirmed'
            action_message = "Thank you for reporting this. For your security, we are immediately blocking your card ending in {card_ending} and will issue a replacement. A fraud dispute has been initiated and you will not be charged for this transaction. You should receive your new card within 5-7 business days.".format(
                card_ending=self.current_case['card_ending']
            )
            
            logger.info(f"Case {case_id}: Customer DENIED transaction - marking as FRAUD")
        
        # Update the database
        success = update_fraud_case_status(case_id, status, outcome)
        
        if success:
            logger.info(f"Successfully updated case {case_id} to status: {status}")
            return f"Case updated successfully. Tell the customer: {action_message}"
        else:
            logger.error(f"Failed to update case {case_id}")
            return "Error updating case status. Please contact technical support."


def prewarm(proc: JobProcess):
    """Prewarm function to initialize resources before agent starts."""
    # Load VAD model
    proc.userdata["vad"] = silero.VAD.load()
    
    # Initialize the fraud database
    logger.info("Initializing fraud database...")
    init_database()
    logger.info("Fraud database ready")


async def entrypoint(ctx: JobContext):
    """Main entrypoint for the fraud alert agent."""
    # Logging setup
    ctx.log_context_fields = {
        "room": ctx.room.name,
    }

    # Set up voice AI pipeline
    session = AgentSession(
        # Speech-to-text (STT) - Deepgram Nova-3 for accurate transcription
        stt=deepgram.STT(model="nova-3"),
        
        # Large Language Model (LLM) - Google Gemini for conversation
        llm=google.LLM(model="gemini-2.5-flash"),
        
        # Text-to-speech (TTS) - Murf Falcon for professional voice
        tts=murf.TTS(
            voice="en-US-matthew",
            style="Conversation",
            tokenizer=tokenize.basic.SentenceTokenizer(min_sentence_len=2),
            text_pacing=True
        ),
        
        # Turn detection for natural conversation flow
        turn_detection=MultilingualModel(),
        vad=ctx.proc.userdata["vad"],
        
        # Preemptive generation for faster responses
        preemptive_generation=True,
    )

    # Metrics collection
    usage_collector = metrics.UsageCollector()

    @session.on("metrics_collected")
    def _on_metrics_collected(ev: MetricsCollectedEvent):
        metrics.log_metrics(ev.metrics)
        usage_collector.collect(ev.metrics)

    async def log_usage():
        summary = usage_collector.get_summary()
        logger.info(f"Usage: {summary}")

    ctx.add_shutdown_callback(log_usage)

    # Start the session with FraudAlertAgent
    await session.start(
        agent=FraudAlertAgent(),
        room=ctx.room,
        room_input_options=RoomInputOptions(
            # Background voice cancellation for clear audio
            noise_cancellation=noise_cancellation.BVC(),
        ),
    )

    # Join the room and connect to the user
    await ctx.connect()
    
    logger.info("Fraud Alert Agent connected and ready")


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))
