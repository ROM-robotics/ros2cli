from ros2cli.node.strategy import NodeStrategy
from ros2topic.verb import VerbExtension

class SubscribersListVerb(VerbExtension):
    def add_arguments(self, parser, cli_name):
        parser.add_argument(
            'topic_name',
            nargs='?',
            help='Name of the ROS topic to get subscribers for (Optional)')

    def main(self, *, args):
        # Terminal Color Codes (ANSI Escape Sequences)
        # Humble ကော Jazzy မှာပါ standard terminal အားလုံးနဲ့ အဆင်ပြေပါတယ်
        COLOR_GREEN = '\033[92m'
        COLOR_RESET = '\033[0m'
        
        # Color မပြောင်းလဲဘဲ သာမန်အတိုင်းထားမည့် System Topics များ
        SYSTEM_TOPICS = ['/parameter_events', '/rosout']

        with NodeStrategy(args) as node:
            if args.topic_name:
                # Target topic တစ်ခုတည်းပေးလျှင် ၎င်း၏ subscriber node names များကိုသာ တန်းပြမည်
                subscribers = node.get_subscriptions_info_by_topic(args.topic_name)
                for s in subscribers:
                    node_path = f"{s.node_namespace}{s.node_name}"
                    # Target ပေးထားသော topic သည် system topic မဟုတ်လျှင် အရောင်ပြောင်းမည်
                    if args.topic_name not in SYSTEM_TOPICS:
                        print(f"{COLOR_GREEN}{node_path}{COLOR_RESET}")
                    else:
                        print(node_path)
            else:
                # Topic မပေးလျှင် active topic အားလုံးကို scan ဖတ်မည်
                topic_names_and_types = node.get_topic_names_and_types()
                for topic_name, _ in topic_names_and_types:
                    subscribers = node.get_subscriptions_info_by_topic(topic_name)
                    sub_names = [f"{s.node_namespace}{s.node_name}" for s in subscribers]
                    
                    if sub_names:
                        for sub in sub_names:
                            # 💡 FIX: System topic မဟုတ်သော ကျန်ကောင်များကို Green Color ပြောင်းလဲခြင်း
                            if topic_name not in SYSTEM_TOPICS:
                                print(f"{COLOR_GREEN}{topic_name} -> {sub}{COLOR_RESET}")
                            else:
                                # System topics များကို သာမန်အတိုင်းပြမည်
                                print(f"{topic_name} -> {sub}")