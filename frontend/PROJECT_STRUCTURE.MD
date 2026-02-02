# Frontend (flutter) project structure

```
📦lib
 ┣ 📂app
 ┃ ┣ 📂core
 ┃ ┃ ┣ 📂api
 ┃ ┃ ┃ ┣ 📜auth_interceptor.dart
 ┃ ┃ ┃ ┗ 📜network_info.dart
 ┃ ┃ ┣ 📂cache
 ┃ ┃ ┃ ┣ 📜cache.dart
 ┃ ┃ ┃ ┣ 📜cache_config.dart
 ┃ ┃ ┃ ┣ 📜cache_entry.dart
 ┃ ┃ ┃ ┣ 📜cache_keys.dart
 ┃ ┃ ┃ ┗ 📜cache_service.dart
 ┃ ┃ ┣ 📂constants
 ┃ ┃ ┃ ┗ 📜app_assets.dart
 ┃ ┃ ┣ 📂enums
 ┃ ┃ ┃ ┣ 📜calendar_enums.dart
 ┃ ┃ ┃ ┣ 📜database_keys_enums.dart
 ┃ ┃ ┃ ┣ 📜local_folders.dart
 ┃ ┃ ┃ ┣ 📜quality_score_enums.dart
 ┃ ┃ ┃ ┣ 📜remote_local.dart
 ┃ ┃ ┃ ┣ 📜user_data_enums.dart
 ┃ ┃ ┃ ┗ 📜unit_system_enums.dart
 ┃ ┃ ┣ 📂errors
 ┃ ┃ ┃ ┣ 📂exceptions
 ┃ ┃ ┃ ┃ ┣ 📜api_exceptions.dart
 ┃ ┃ ┃ ┃ ┣ 📜exceptions.dart
 ┃ ┃ ┃ ┃ ┗ 📜item_exceptions.dart
 ┃ ┃ ┃ ┗ 📂failures
 ┃ ┃ ┃ ┃ ┣ 📜auth_failures.dart
 ┃ ┃ ┃ ┃ ┣ 📜cache_failures.dart
 ┃ ┃ ┃ ┃ ┣ 📜camera_failures.dart
 ┃ ┃ ┃ ┃ ┣ 📜failure.dart
 ┃ ┃ ┃ ┃ ┣ 📜failures.dart
 ┃ ┃ ┃ ┃ ┣ 📜general_failures.dart
 ┃ ┃ ┃ ┃ ┣ 📜language_failures.dart
 ┃ ┃ ┃ ┃ ┣ 📜network_failures.dart
 ┃ ┃ ┃ ┃ ┗ 📜item_processing_failures.dart
 ┃ ┃ ┣ 📂helper_screens
 ┃ ┃ ┃ ┣ 📂not_found_screen
 ┃ ┃ ┃ ┃ ┗ 📜not_found_screen.dart
 ┃ ┃ ┃ ┗ 📂update_version
 ┃ ┃ ┃ ┃ ┣ 📜update_version_bindings.dart
 ┃ ┃ ┃ ┃ ┣ 📜update_version_controller.dart
 ┃ ┃ ┃ ┃ ┗ 📜update_version_screen.dart
 ┃ ┃ ┣ 📂analytics_core
 ┃ ┃ ┃ ┗ 📂domain
 ┃ ┃ ┃ ┃ ┗ 📂entities
 ┃ ┃ ┃ ┃ ┃ ┣ 📜daily_stats_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜full_screen_stats.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜entry_metadata.dart
 ┃ ┃ ┣ 📂service
 ┃ ┃ ┃ ┣ 📂service_sources
 ┃ ┃ ┃ ┃ ┣ 📂auth
 ┃ ┃ ┃ ┃ ┃ ┣ 📂data
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📂datasources
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜auth_local_datasource.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜fundamental_supabase_remote_datasource.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📂models
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜auth_state_model.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜user_model.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜version_model.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜fundamental_auth_repository_impl.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📂domain
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📂entities
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜user_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📂enums
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜auth_related_enums.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜fundamental_auth_repository.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📂usecases
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜check_auth_status.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜check_first_login_status.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜set_onboarding_completed.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜subscribe_to_auth_changes.dart
 ┃ ┃ ┃ ┃ ┣ 📂subscription
 ┃ ┃ ┃ ┃ ┃ ┣ 📂data
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📂datasources
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜subscription_remote_datasource.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📂models
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜subscription_model.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜subscription_repository_impl.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📂domain
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📂entities
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜subscription_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜subscription_repository.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📂usecases
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜check_entitlement_usecase.dart
 ┃ ┃ ┃ ┃ ┗ 📂version_control
 ┃ ┃ ┃ ┃ ┃ ┣ 📂datasources
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📂datasources
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜version_local_datasources.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜version_remote_datasource.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📂models
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜version_model.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📂repository
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜version_support_repositories.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜version_support_repository_impl.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📂domain
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📂entity
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜version_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜version_support_repositories.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📂usecases
 ┃ ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜check_version_support.dart
 ┃ ┃ ┃ ┣ 📜auth_service.dart
 ┃ ┃ ┃ ┣ 📜subscription_service.dart
 ┃ ┃ ┃ ┗ 📜version_control_service.dart
 ┃ ┃ ┣ 📂theme
 ┃ ┃ ┃ ┣ 📜app_text_styles.dart
 ┃ ┃ ┃ ┣ 📜app_theme.dart
 ┃ ┃ ┃ ┗ 📜status_colors.dart
 ┃ ┃ ┣ 📂utils
 ┃ ┃ ┃ ┣ 📂widgets
 ┃ ┃ ┃ ┃ ┗ 📜custom_snackbar_widget.dart
 ┃ ┃ ┃ ┗ 📜snackbars_service.dart
 ┃ ┃ ┗ 📂widgets
 ┃ ┃ ┃ ┗ 📜botton_navigation_bar.dart
 ┃ ┣ 📂features
 ┃ ┃ ┣ 📂auth_screen
 ┃ ┃ ┃ ┣ 📂data
 ┃ ┃ ┃ ┃ ┣ 📂datasources
 ┃ ┃ ┃ ┃ ┃ ┗ 📂remote
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜login_supabase_remote_datasource.dart
 ┃ ┃ ┃ ┃ ┣ 📂models
 ┃ ┃ ┃ ┃ ┃ ┗ 📜user_model.dart
 ┃ ┃ ┃ ┃ ┗ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┗ 📜auth_repository_impl.dart
 ┃ ┃ ┃ ┣ 📂domain
 ┃ ┃ ┃ ┃ ┣ 📂entities
 ┃ ┃ ┃ ┃ ┃ ┗ 📜user.dart
 ┃ ┃ ┃ ┃ ┣ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┗ 📜auth_repository.dart
 ┃ ┃ ┃ ┃ ┗ 📂usecase
 ┃ ┃ ┃ ┃ ┃ ┗ 📜auth_usecases.dart
 ┃ ┃ ┃ ┗ 📂presentation
 ┃ ┃ ┃ ┃ ┣ 📂bindings
 ┃ ┃ ┃ ┃ ┃ ┗ 📜auth_screen_bindings.dart
 ┃ ┃ ┃ ┃ ┣ 📂controllers
 ┃ ┃ ┃ ┃ ┃ ┣ 📜auth_screen_controller.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜auth_state.dart
 ┃ ┃ ┃ ┃ ┣ 📂screens
 ┃ ┃ ┃ ┃ ┃ ┣ 📜login_screen.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜reset_password_screen.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜signup_screen.dart
 ┃ ┃ ┃ ┃ ┣ 📂sections
 ┃ ┃ ┃ ┃ ┃ ┣ 📜forgot_password_bottom_sheet.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜login_form_section.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜reset_password_section.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜signup_form_section.dart
 ┃ ┃ ┃ ┃ ┗ 📂widgets
 ┃ ┃ ┃ ┃ ┃ ┣ 📜auth_button_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜auth_header_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜auth_text_field_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜divider_with_text_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜scrollable_form_container_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜social_login_button_widget.dart
 ┃ ┃ ┣ 📂partner_portal
 ┃ ┃ ┃ ┣ 📂data
 ┃ ┃ ┃ ┃ ┣ 📂datasources
 ┃ ┃ ┃ ┃ ┃ ┣ 📂local
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜temp.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📂remote
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜partner_remote_datasource.dart
 ┃ ┃ ┃ ┃ ┣ 📂models
 ┃ ┃ ┃ ┃ ┃ ┣ 📜dashboard_screen_model.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜finance_model.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜payout_model.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜profile_model.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜stats_model.dart
 ┃ ┃ ┃ ┃ ┗ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┗ 📜partner_panel_repositories_impl.dart
 ┃ ┃ ┃ ┣ 📂domain
 ┃ ┃ ┃ ┃ ┣ 📂entity
 ┃ ┃ ┃ ┃ ┃ ┣ 📜dashboard_screen_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜finance_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜payout_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜profile_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜stats_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜update_entity.dart
 ┃ ┃ ┃ ┃ ┣ 📂enums
 ┃ ┃ ┃ ┃ ┃ ┣ 📜code_status.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜payout_method.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜payout_status.dart
 ┃ ┃ ┃ ┃ ┣ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┗ 📜partner_panel_repostiories.dart
 ┃ ┃ ┃ ┃ ┗ 📂usecases
 ┃ ┃ ┃ ┃ ┃ ┣ 📜get_initial_data_uc.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜make_payout_uc.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜update_details_uc.dart
 ┃ ┃ ┃ ┗ 📂presentation
 ┃ ┃ ┃ ┃ ┣ 📂bindings
 ┃ ┃ ┃ ┃ ┃ ┗ 📜partner_panel_bindings.dart
 ┃ ┃ ┃ ┃ ┣ 📂controllers
 ┃ ┃ ┃ ┃ ┃ ┗ 📜partner_panel_controller.dart
 ┃ ┃ ┃ ┃ ┣ 📂screens
 ┃ ┃ ┃ ┃ ┃ ┗ 📜partner_panel_screen.dart
 ┃ ┃ ┃ ┃ ┣ 📂sections
 ┃ ┃ ┃ ┃ ┃ ┣ 📜account_balance_section.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜help_policy_section.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜payouts_section.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜referal_code_section.dart
 ┃ ┃ ┃ ┃ ┗ 📂widgets
 ┃ ┃ ┃ ┃ ┃ ┣ 📜account_balance_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜account_status_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜custom_divider_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜help_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜payapl_switch_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜payouts_history_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜paypal_email_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜plan_details_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜referral_code_widget.dart
 ┃ ┃ ┣ 📂main_dashboard
 ┃ ┃ ┃ ┣ 📂data
 ┃ ┃ ┃ ┃ ┣ 📂datasource
 ┃ ┃ ┃ ┃ ┃ ┣ 📂cache
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜dashboard_cache_datasource.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜daily_goal_model_cache.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📂local
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜dashboard_localdatasource.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📂remote
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜dashboard_remotedatasource.dart
 ┃ ┃ ┃ ┃ ┣ 📂models
 ┃ ┃ ┃ ┃ ┃ ┗ 📜activity_model.dart
 ┃ ┃ ┃ ┃ ┗ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┗ 📜dashboard_repositories_impl.dart
 ┃ ┃ ┃ ┣ 📂domain
 ┃ ┃ ┃ ┃ ┣ 📂entities
 ┃ ┃ ┃ ┃ ┃ ┗ 📜activity_entity.dart
 ┃ ┃ ┃ ┃ ┣ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┗ 📜dashboard_repositories.dart
 ┃ ┃ ┃ ┃ ┗ 📂usecases
 ┃ ┃ ┃ ┃ ┃ ┣ 📜dashboard_usecases.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜activity_log_usecases.dart
 ┃ ┃ ┃ ┗ 📂presentation
 ┃ ┃ ┃ ┃ ┣ 📂bindings
 ┃ ┃ ┃ ┃ ┃ ┗ 📜dashboard_bindings.dart
 ┃ ┃ ┃ ┃ ┣ 📂controllers
 ┃ ┃ ┃ ┃ ┃ ┣ 📜chart_controller.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜dashboard_screen_controller.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜stats_panel_controller.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜activity_controller.dart
 ┃ ┃ ┃ ┃ ┣ 📂screen
 ┃ ┃ ┃ ┃ ┃ ┣ 📜dashboard_screen.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜activity_screen.dart
 ┃ ┃ ┃ ┃ ┣ 📂sections
 ┃ ┃ ┃ ┃ ┃ ┣ 📜primary_metrics_section.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜secondary_chart_section.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜time_period_section.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜input_dialog_section.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜daily_progress_section.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜trend_chart_section.dart
 ┃ ┃ ┃ ┃ ┗ 📂widgets
 ┃ ┃ ┃ ┃ ┃ ┣ 📜primary_stats_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜secondary_widget_chart.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜progress_indicator_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜linear_progress_bar.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜summary_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜trend_widget_chart.dart
 ┃ ┃ ┣ 📂setup_wizard
 ┃ ┃ ┃ ┣ 📂data
 ┃ ┃ ┃ ┃ ┣ 📂datasources
 ┃ ┃ ┃ ┃ ┃ ┣ 📂local
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜wizard_local_datasources.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📂remote
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜temp.dart
 ┃ ┃ ┃ ┃ ┣ 📂models
 ┃ ┃ ┃ ┃ ┃ ┗ 📜wizard_page_model.dart
 ┃ ┃ ┃ ┃ ┗ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┗ 📜wizard_repositories_impl.dart
 ┃ ┃ ┃ ┣ 📂domain
 ┃ ┃ ┃ ┃ ┣ 📂entities
 ┃ ┃ ┃ ┃ ┃ ┣ 📜requirements_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜wizard_page_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜user_profile_entity.dart
 ┃ ┃ ┃ ┃ ┣ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┗ 📜wizard_repositories.dart
 ┃ ┃ ┃ ┃ ┗ 📂usecases
 ┃ ┃ ┃ ┃ ┃ ┗ 📜wizard_usecases.dart
 ┃ ┃ ┃ ┗ 📂presentation
 ┃ ┃ ┃ ┃ ┣ 📂bindings
 ┃ ┃ ┃ ┃ ┃ ┗ 📜wizard_bindings.dart
 ┃ ┃ ┃ ┃ ┣ 📂components
 ┃ ┃ ┃ ┃ ┃ ┣ 📜wizard_header.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜wizard_options_page.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜wizard_slider_page.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜option_widget.dart
 ┃ ┃ ┃ ┃ ┣ 📂controller
 ┃ ┃ ┃ ┃ ┃ ┗ 📜wizard_controller.dart
 ┃ ┃ ┃ ┃ ┗ 📂screens
 ┃ ┃ ┃ ┃ ┃ ┣ 📜analysis_information_show.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜calculating_results_screen.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜wizard_screen.dart
 ┃ ┃ ┣ 📂inventory_explorer
 ┃ ┃ ┃ ┣ 📂data
 ┃ ┃ ┃ ┃ ┣ 📂datasources
 ┃ ┃ ┃ ┃ ┃ ┣ 📂local
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜explorer_local_datasource.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📂remote
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜explorer_remote_datasource.dart
 ┃ ┃ ┃ ┃ ┣ 📂mappers
 ┃ ┃ ┃ ┃ ┃ ┗ 📜daily_stats_mapper.dart
 ┃ ┃ ┃ ┃ ┣ 📂models
 ┃ ┃ ┃ ┃ ┃ ┣ 📜daily_supply_model.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜daily_limits_model.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜initial_screen_info_dto.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜panel_model.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜single_item_model.dart
 ┃ ┃ ┃ ┃ ┗ 📂repositoriesIMPL
 ┃ ┃ ┃ ┃ ┃ ┗ 📜explorer_repositories_impl.dart
 ┃ ┃ ┃ ┣ 📂domain
 ┃ ┃ ┃ ┃ ┣ 📂entities
 ┃ ┃ ┃ ┃ ┃ ┗ 📂up
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜panel_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜single_item_entity.dart
 ┃ ┃ ┃ ┃ ┣ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┗ 📜explorer_repositories.dart
 ┃ ┃ ┃ ┃ ┗ 📂usecases
 ┃ ┃ ┃ ┃ ┃ ┗ 📜explorer_usecases.dart
 ┃ ┃ ┃ ┗ 📂presentation
 ┃ ┃ ┃ ┃ ┣ 📂bindings
 ┃ ┃ ┃ ┃ ┃ ┗ 📜explorer_bindings.dart
 ┃ ┃ ┃ ┃ ┣ 📂controllers
 ┃ ┃ ┃ ┃ ┃ ┣ 📜expansion_tile_panel_controller.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜explorer_controller.dart
 ┃ ┃ ┃ ┃ ┣ 📂screens
 ┃ ┃ ┃ ┃ ┃ ┗ 📜explorer_screen.dart
 ┃ ┃ ┃ ┃ ┣ 📂sections
 ┃ ┃ ┃ ┃ ┃ ┣ 📜bottom_stats_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜middle_items_list.dart
 ┃ ┃ ┃ ┃ ┗ 📂widgets
 ┃ ┃ ┃ ┃ ┃ ┣ 📂bottom_stats
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜stats_circular_overflow.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜stats_circular_progress.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜stats_loading.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📂calendar
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜top_calendar_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📂middle_items_list
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜expansion_tile_panel.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜items_list.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜trailing_widget.dart
 ┃ ┃ ┣ 📂item_scanner
 ┃ ┃ ┃ ┣ 📂data
 ┃ ┃ ┃ ┃ ┣ 📂datasources
 ┃ ┃ ┃ ┃ ┃ ┣ 📂local
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜gallery_local_datasource.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜photo_cache_local_datasources.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜save_photo_datasource.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📂remote
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜external_api_service_remotedatasources.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜remote_counting_datasource.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜remote_stats_save_datasource.dart
 ┃ ┃ ┃ ┃ ┣ 📂mappers
 ┃ ┃ ┃ ┃ ┃ ┗ 📜image_mapper.dart
 ┃ ┃ ┃ ┃ ┣ 📂models
 ┃ ┃ ┃ ┃ ┃ ┣ 📜composite_item_model.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜gallery_photo_model.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜processed_result_model.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜search_item_model.dart
 ┃ ┃ ┃ ┃ ┗ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┣ 📜qr_scan_repositories_impl.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜camera_repositories_impl.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜desc_repositories_impl.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜gallery_repositories_impl.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜stats_repositories_impl.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜search_item_repositoreis_impl.dart
 ┃ ┃ ┃ ┣ 📂domain
 ┃ ┃ ┃ ┃ ┣ 📂entity
 ┃ ┃ ┃ ┃ ┃ ┣ 📂down
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜composite_item_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜gallery_photo_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📂up
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜processed_result_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜calculated_stats_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜search_entity.dart
 ┃ ┃ ┃ ┃ ┣ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┣ 📜qr_scan_repositories.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜camera_repositories.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜desc_repositories.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜gallery_repositories.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜stats_repositories.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜search_desc_repositories.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜search_item_repositories.dart
 ┃ ┃ ┃ ┃ ┗ 📂usecases
 ┃ ┃ ┃ ┃ ┃ ┣ 📜ai_recognition_camera_use_cases.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜ai_description_usecases.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜qr_scan_usecases.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜gallery_photo_usecases.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜save_entry_usecases.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜search_item_usecases.dart
 ┃ ┃ ┃ ┗ 📂presentation
 ┃ ┃ ┃ ┃ ┣ 📂bindings
 ┃ ┃ ┃ ┃ ┃ ┣ 📜ai_camera_bindings.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜ai_description_bindings.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜qr_scan_bindings.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜entry_stats_bindings.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜search_item_bindings.dart
 ┃ ┃ ┃ ┃ ┣ 📂components
 ┃ ┃ ┃ ┃ ┃ ┣ 📂image
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜animated_scan_line.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜blur_background.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜bottom_controlls.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜camera_loading_indicator.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜camera_preview_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜gallery_bottom_sheet.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜modern_loading_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜no_camera_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜top_logo_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📂entry_stats
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜entry_stat_image_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📂search
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜build_image_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜searched_item_widget.dart
 ┃ ┃ ┃ ┃ ┣ 📂controllers
 ┃ ┃ ┃ ┃ ┃ ┣ 📜qr_scan_screen_controller.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜camera_screen_controller.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜description_screen_controller.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜gallery_controller.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜save_entry_screen_controller.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜search_item_screen_controller.dart
 ┃ ┃ ┃ ┃ ┣ 📂screens
 ┃ ┃ ┃ ┃ ┃ ┣ 📂native_qr_scanner
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜qr_scan_screen.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜scanning_line.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📂not_found
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜item_not_found_helper_screen.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜ai_recognition_camera_screen.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜ai_description_screen.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜entry_stats_screen.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜search_item_screen.dart
 ┃ ┃ ┃ ┃ ┗ 📂sections
 ┃ ┃ ┃ ┃ ┃ ┣ 📂qr_code
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜temp.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📂camera
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜temp.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📂search
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜item_listing_section.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜search_section.dart
 ┃ ┃ ┣ 📂onboarding
 ┃ ┃ ┃ ┣ 📂data
 ┃ ┃ ┃ ┃ ┣ 📂datasources
 ┃ ┃ ┃ ┃ ┃ ┗ 📂local
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜onboarding_local_datasource.dart
 ┃ ┃ ┃ ┃ ┣ 📂models
 ┃ ┃ ┃ ┃ ┃ ┗ 📜onboarding_page_model.dart
 ┃ ┃ ┃ ┃ ┗ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┗ 📜onboarding_repository_impl.dart
 ┃ ┃ ┃ ┣ 📂domain
 ┃ ┃ ┃ ┃ ┣ 📂entities
 ┃ ┃ ┃ ┃ ┃ ┗ 📜onboarding_page_entity.dart
 ┃ ┃ ┃ ┃ ┣ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┗ 📜onboarding_repository.dart
 ┃ ┃ ┃ ┃ ┗ 📂usecases
 ┃ ┃ ┃ ┃ ┃ ┗ 📜get_onboarding_pages.dart
 ┃ ┃ ┃ ┗ 📂presentation
 ┃ ┃ ┃ ┃ ┣ 📂bindings
 ┃ ┃ ┃ ┃ ┃ ┗ 📜onboarding_binding.dart
 ┃ ┃ ┃ ┃ ┣ 📂controllers
 ┃ ┃ ┃ ┃ ┃ ┗ 📜onboarding_controller.dart
 ┃ ┃ ┃ ┃ ┣ 📂screens
 ┃ ┃ ┃ ┃ ┃ ┗ 📜onboarding_screen.dart
 ┃ ┃ ┃ ┃ ┣ 📂sections
 ┃ ┃ ┃ ┃ ┃ ┗ 📜onboarding_section.dart
 ┃ ┃ ┃ ┃ ┗ 📂widgets
 ┃ ┃ ┃ ┃ ┃ ┣ 📜onboarding_bottom_bar_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜onboarding_page_widget.dart
 ┃ ┃ ┣ 📂payments
 ┃ ┃ ┃ ┣ 📂data
 ┃ ┃ ┃ ┃ ┣ 📂datasources
 ┃ ┃ ┃ ┃ ┃ ┣ 📜remote_datasource.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜billing_provider_remote.dart
 ┃ ┃ ┃ ┃ ┣ 📂models
 ┃ ┃ ┃ ┃ ┃ ┗ 📜referral_code_model.dart
 ┃ ┃ ┃ ┃ ┗ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┗ 📜subscription_screen_repositories_impl.dart
 ┃ ┃ ┃ ┣ 📂domain
 ┃ ┃ ┃ ┃ ┣ 📂entities
 ┃ ┃ ┃ ┃ ┃ ┗ 📜referral_code_entity.dart
 ┃ ┃ ┃ ┃ ┣ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┗ 📜subscription_screen_repositories.dart
 ┃ ┃ ┃ ┃ ┗ 📂usecases
 ┃ ┃ ┃ ┃ ┃ ┣ 📜get_setted_referral_usecase.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜subscription_screen_usecases.dart
 ┃ ┃ ┃ ┗ 📂presentation
 ┃ ┃ ┃ ┃ ┣ 📂bindings
 ┃ ┃ ┃ ┃ ┃ ┣ 📜paywall_bindings.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜subscriptions_bindings.dart
 ┃ ┃ ┃ ┃ ┣ 📂controllers
 ┃ ┃ ┃ ┃ ┃ ┣ 📜paywall_controller.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜subscription_screen_controller.dart
 ┃ ┃ ┃ ┃ ┣ 📂screens
 ┃ ┃ ┃ ┃ ┃ ┣ 📜paywall_screen.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜subscription_screen.dart
 ┃ ┃ ┃ ┃ ┣ 📂sections
 ┃ ┃ ┃ ┃ ┃ ┣ 📜information_section.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜referral_bottom_sheet_section.dart
 ┃ ┃ ┃ ┃ ┗ 📂widgets
 ┃ ┃ ┃ ┃ ┃ ┣ 📜billing_details_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜cancel_subscription_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜referral_info_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜subsctiption_status_widget.dart
 ┃ ┃ ┣ 📂settings
 ┃ ┃ ┃ ┣ 📂data
 ┃ ┃ ┃ ┃ ┣ 📂datasources
 ┃ ┃ ┃ ┃ ┃ ┣ 📂local
 ┃ ┃ ┃ ┃ ┃ ┃ ┣ 📜language_localdatasource.dart
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜profile_details_localdatasource.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📂remote
 ┃ ┃ ┃ ┃ ┃ ┃ ┗ 📜profile_details_remotedatasource.dart
 ┃ ┃ ┃ ┃ ┣ 📂models
 ┃ ┃ ┃ ┃ ┃ ┗ 📜profile_details_model.dart
 ┃ ┃ ┃ ┃ ┗ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┣ 📜language_repositories_impl.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜preference_adjust_repositories_impl.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜profile_repositories_impl.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜settings_repositories_impl.dart
 ┃ ┃ ┃ ┣ 📂domain
 ┃ ┃ ┃ ┃ ┣ 📂entities
 ┃ ┃ ┃ ┃ ┃ ┣ 📜language_tile_entity.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜profile_details_entity.dart
 ┃ ┃ ┃ ┃ ┣ 📂repositories
 ┃ ┃ ┃ ┃ ┃ ┣ 📜language_repositories.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜preference_adjust_repositories.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜profile_repositories.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜settings_repositories.dart
 ┃ ┃ ┃ ┃ ┗ 📂usecases
 ┃ ┃ ┃ ┃ ┃ ┣ 📜language_usecases.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜preference_usecases.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜profile_details_usecases.dart
 ┃ ┃ ┃ ┗ 📂presentation
 ┃ ┃ ┃ ┃ ┣ 📂bindings
 ┃ ┃ ┃ ┃ ┃ ┣ 📜language_bindings.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜preference_adjust_bindings.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜profile_data_bindings.dart
 ┃ ┃ ┃ ┃ ┣ 📂controllers
 ┃ ┃ ┃ ┃ ┃ ┣ 📜language_controller.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜preference_adjust_controller.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜profile_data_controller.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜settings_controller.dart
 ┃ ┃ ┃ ┃ ┣ 📂screens
 ┃ ┃ ┃ ┃ ┃ ┣ 📜language_select.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜preference_adjust_screen.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜profile_details_screen.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜settings_screen.dart
 ┃ ┃ ┃ ┃ ┣ 📂sections
 ┃ ┃ ┃ ┃ ┃ ┣ 📜app_information_section.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜header_section.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜language_tiles_section.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜stats_summary_section.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜preference_adjust_section.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜profile_section.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜setting_tiles_section.dart
 ┃ ┃ ┃ ┃ ┗ 📂widgets
 ┃ ┃ ┃ ┃ ┃ ┣ 📜dark_mode_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜feature_request_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜goal_target_tile.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜language_tile.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜logout_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜preference_adjust_widget.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜stats_tile.dart
 ┃ ┃ ┃ ┃ ┃ ┣ 📜profile_data_tile.dart
 ┃ ┃ ┃ ┃ ┃ ┗ 📜setting_option_tile.dart
 ┃ ┃ ┗ 📂splash
 ┃ ┃ ┃ ┗ 📂presentation
 ┃ ┃ ┃ ┃ ┣ 📂bindings
 ┃ ┃ ┃ ┃ ┃ ┗ 📜splash_binding.dart
 ┃ ┃ ┃ ┃ ┣ 📂controllers
 ┃ ┃ ┃ ┃ ┃ ┗ 📜splash_controller.dart
 ┃ ┃ ┃ ┃ ┗ 📂screens
 ┃ ┃ ┃ ┃ ┃ ┗ 📜splash_screen.dart
 ┃ ┣ 📂routes
 ┃ ┃ ┣ 📂app_scaffold
 ┃ ┃ ┃ ┣ 📂widgets
 ┃ ┃ ┃ ┃ ┗ 📜custom_bottom_nav.dart
 ┃ ┃ ┃ ┣ 📜main_scaffold.dart
 ┃ ┃ ┃ ┣ 📜main_scaffold_bindings.dart
 ┃ ┃ ┃ ┗ 📜main_scaffold_controller.dart
 ┃ ┃ ┣ 📂bindings
 ┃ ┃ ┃ ┗ 📜initial_bindings.dart
 ┃ ┃ ┣ 📂middlewares
 ┃ ┃ ┃ ┣ 📜auth_middleware.dart
 ┃ ┃ ┃ ┗ 📜partner_middleware.dart
 ┃ ┃ ┗ 📜app_screens.dart
 ┃ ┗ 📂translation
 ┃ ┃ ┣ 📜messages.dart
 ┃ ┃ ┗ 📜translation_controller.dart
 ┗ 📜main.dart
 ```