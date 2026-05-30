from ros2cli.node.strategy import NodeStrategy
from ros2topic.verb import VerbExtension

class PublishersListVerb(VerbExtension):
    def add_arguments(self, parser, cli_name):
        parser.add_argument(
            'topic_name',
            nargs='?',
            help='Name of the ROS topic to get publishers for (Optional)')

    def main(self, *, args):
        # Terminal Color Codes (ANSI Escape Sequences)
        COLOR_BLUE = '\033[94m'
        COLOR_RESET = '\033[0m'
        
        # Color မပြောင်းလဲဘဲ သာမန်အတိုင်းထားမည့် System Topics များ
        SYSTEM_TOPICS = ['/parameter_events', '/rosout']

        with NodeStrategy(args) as node:
            if args.topic_name:
                # Target topic တစ်ခုတည်းပေးလျှင် ၎င်း၏ publisher node names များကိုသာ တန်းပြမည်
                publishers = node.get_publishers_info_by_topic(args.topic_name)
                for p in publishers:
                    node_path = f"{p.node_namespace}{p.node_name}"
                    # Target ပေးထားသော topic သည် system topic မဟုတ်လျှင် အပြာရောင်ပြမည်
                    if args.topic_name not in SYSTEM_TOPICS:
                        print(f"{COLOR_BLUE}{node_path}{COLOR_RESET}")
                    else:
                        print(node_path)
            else:
                # Topic မပေးလျှင် active topic အားလုံးကို scan ဖတ်မည်
                topic_names_and_types = node.get_topic_names_and_types()
                for topic_name, _ in topic_names_and_types:
                    publishers = node.get_publishers_info_by_topic(topic_name)
                    pub_names = [f"{p.node_namespace}{p.node_name}" for p in publishers]
                    
                    # Publisher ရှိတဲ့ ကောင်တွေကိုသာ အောက်ပါအတိုင်း ထုတ်ပြမည်
                    if pub_names:
                        for pub in pub_names:
                            # 💡 FIX: System topic မဟုတ်သော ကျန်ကောင်များကို Blue Color ပြောင်းလဲခြင်း
                            if topic_name not in SYSTEM_TOPICS:
                                print(f"{COLOR_BLUE}{topic_name} -> {pub}{COLOR_RESET}")
                            else:
                                # System topics များကို သာမန်အတိုင်းပြမည်
                                print(f"{topic_name} -> {pub}")