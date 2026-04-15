package me.sun.learnplugins;


import me.sun.learnplugins.commands.FeedCommand;
import me.sun.learnplugins.commands.GodCommand;
import org.bukkit.plugin.java.JavaPlugin;

public final class LearnPlugins extends JavaPlugin {

    @Override
    public void onEnable() {

        getLogger().info("Sun's Plugins Open!!");

        getCommand("god").setExecutor(new GodCommand());
        getCommand("feed").setExecutor(new FeedCommand());

    }
}
