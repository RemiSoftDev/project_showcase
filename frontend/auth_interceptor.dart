import 'package:dio/dio.dart';
import 'package:supabase_flutter/supabase_flutter.dart';

class AuthInterceptor extends QueuedInterceptor {
  
  @override
  void onRequest(RequestOptions options, RequestInterceptorHandler handler) async {
    try {
      // Get current session from Supabase
      final session = Supabase.instance.client.auth.currentSession;
      final accessToken = session?.accessToken;

      if (accessToken != null) {
        // Add auth token to headers
        options.headers['Authorization'] = 'Bearer $accessToken';
      }
      
      // Continue with the request
      return handler.next(options);
    } catch (e) {
      // If something goes wrong (storage error etc), proceed without token
      return handler.next(options);
    }
  }

}