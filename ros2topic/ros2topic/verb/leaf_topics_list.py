from ros2cli.node.strategy import NodeStrategy
from ros2topic.verb import VerbExtension

class LeafTopicsListVerb(VerbExtension):
    def add_arguments(self, parser, cli_name):
        # CLI Argument မလိုအပ်ပါ
        pass

    def main(self, *, args):
        # Terminal Color Codes (ANSI Escape Sequences)
        COLOR_GREEN = '\033[92m'
        COLOR_BLUE = '\033[94m'
        COLOR_RESET = '\033[0m'

        with NodeStrategy(args) as node:
            topic_names_and_types = node.get_topic_names_and_types()

            # Filter လုပ်ပစ်ရမည့် ROS 2 System-wide Internal Topics များ စာရင်း
            SYSTEM_TOPICS = ['/parameter_events', '/rosout']

            for topic_name, _ in topic_names_and_types:
                # SYSTEM_TOPICS ဖြစ်လျှင် ချက်ချင်းကျော်သွားမည်
                if topic_name in SYSTEM_TOPICS:
                    continue

                publishers = node.get_publishers_info_by_topic(topic_name)
                subscribers = node.get_subscriptions_info_by_topic(topic_name)

                num_pubs = len(publishers)
                num_subs = len(subscribers)

                # 💡 FIX: Connection မစုံသော Leaf Topics များကို သတ်မှတ်ထားသော အရောင်များဖြင့် ခွဲခြားပြသမည်
                if num_pubs > 0 and num_subs == 0:
                    # Dangling Publisher ကို အပြာရောင် (Blue) ပြမည်
                    print(f"{COLOR_BLUE}{topic_name} [Dangling Publisher]{COLOR_RESET}")
                elif num_pubs == 0 and num_subs > 0:
                    # Orphaned Subscriber ကို အစိမ်းရောင် (Green) ပြမည်
                    print(f"{COLOR_GREEN}{topic_name} [Orphaned Subscriber]{COLOR_RESET}")