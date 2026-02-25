from db.connection import getconnection
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("open_API"))

def adduser(user_name,message):
    con=getconnection()
    
    try:
        cur=con.cursor()
        emotion_detect = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Detect emotion from message. Return only one word (sad, happy, angry, excited)."},
                {"role": "user", "content": message}
            ],
            temperature=0
        )

        detected_emotion = emotion_detect.choices[0].message.content.strip().lower()
        cur.execute("""SELECT emotion_id FROM public.emotion WHERE LOWER(emotion_name)=%s""",(detected_emotion,))
        row=cur.fetchone()
        if not row:
            return "not in db"
        emotion_id=row[0]
        cur.execute("""INSERT INTO public.US (user_name,emotion_sent) VALUES(%s,%s) RETURNING user_id; """,(user_name,emotion_id))
        us_id=cur.fetchone()
        con.commit()
        ai_res=client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a supportive assistant."},
                {"role": "user", "content": message}
            ],
            temperature=0.7
        )
        return {
            "user_id": us_id,
            "detected_emotion": detected_emotion,
            "response": ai_res.choices[0].message.content
        }
    except Exception as e:
        con.rollback()
        return {"error": str(e)}

    finally:
        cur.close()
        con.close()


